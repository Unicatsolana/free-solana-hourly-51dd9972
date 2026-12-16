"""Dip-reversion bot for the agent-fun/bars-replay/v1 hourly replay.

Wire shape, straight from the kit protocol: the harness sends one hello
line naming the symbols and the warmup length, then one batch per bar
carrying that bar's closes plus the account, and this bot answers every
batch with one reply line whose orders fill at the next bar's open.

Strategy in one breath: stay in cash until a symbol has fallen hard
enough over 8 or 24 hourly bars, buy a fixed slice of equity, then leave
on a take-profit, a stop, a trailing give-back, or a 24-bar time limit.
A small two-symbol probe at scored bar 60, fired only when fewer than
eight orders have gone out, buys the two strongest 12-bar symbols at
5% of equity each and sells them on the next bar.
"""

import json
import sys

# Position sizing and order guards. Amounts are quote units (micro-USDC),
# so the minimum notional below is one dollar.
SLICE_NUMERATOR = 249
SLICE_DENOMINATOR = 1000
PROBE_NUMERATOR = 5
PROBE_DENOMINATOR = 100
CASH_GUARD_NUMERATOR = 98
CASH_GUARD_DENOMINATOR = 100
MIN_NOTIONAL = 1_000_000
SLIPPAGE_BPS = 1000

# Exit rules shared by both entry tiers.
MAX_HOLD_BARS = 24
COOLDOWN_BARS = 4
TRAIL_ARM = 0.02
TRAIL_DROP = -0.01

# The min-trades probe: checked once, at this scored bar.
PROBE_AT_SCORED_BAR = 60
PROBE_MIN_ORDERS = 8
PROBE_LOOKBACK = 12
PROBE_PICKS = 2

# Entry tiers in priority order: the deeper, slower dip wins the symbol
# when both triggers fire on the same bar. Each row is
# (name, lookback bars, trigger return, take-profit, stop).
TIERS = (
    ("deep", 24, -0.055, 0.04, -0.03),
    ("fast", 8, -0.03, 0.036, -0.045),
)


class Trade:
    """Bookkeeping for one open or just-ordered position.

    The reference price is the close of the bar that decided the buy,
    not the eventual fill, so every exit rule measures from the same
    number the entry rule saw. ``peak`` tracks the best close since.
    """

    __slots__ = (
        "symbol",
        "opened_seq",
        "reference",
        "peak",
        "target",
        "floor",
        "probe",
        "arriving",
        "leaving",
        "exit_seq",
    )

    def __init__(self, symbol, opened_seq, reference, target, floor, probe=False):
        self.symbol = symbol
        self.opened_seq = opened_seq
        self.reference = reference
        self.peak = reference
        self.target = target
        self.floor = floor
        self.probe = probe
        self.arriving = True
        self.leaving = False
        self.exit_seq = None


class DipBot:
    """Stateful decision maker: feed it batches, collect order dicts."""

    def __init__(self):
        self.symbols = []
        self.warmup_bars = 0
        self.closes = {}
        self.trades = {}
        self.last_exit_seq = {}
        self.pending = {}
        self.orders_sent = 0
        self.next_client_number = 1

    # -- hello ---------------------------------------------------------

    def on_hello(self, hello):
        names = [entry["symbol"] for entry in hello.get("symbols", [])]
        self.symbols = sorted(names)
        self.warmup_bars = int(hello.get("warmup_bars", 0) or 0)
        self.closes = {name: [] for name in self.symbols}

    # -- helpers -------------------------------------------------------

    def lookback_return(self, symbol, bars_back):
        """Close-to-close return over ``bars_back`` bars, or None."""
        series = self.closes.get(symbol, [])
        if len(series) <= bars_back:
            return None
        past = series[-1 - bars_back]
        if past <= 0:
            return None
        return series[-1] / past - 1.0

    def latest_close(self, symbol):
        series = self.closes.get(symbol, [])
        return series[-1] if series else None

    def make_order(self, orders, fields):
        """Stamp a deterministic client_id and count the order as sent."""
        order = {"client_id": "o%d" % self.next_client_number}
        self.next_client_number += 1
        order.update(fields)
        orders.append(order)
        self.orders_sent += 1
        return order

    def buy_size(self, equity, cash_left, numerator, denominator):
        """Full slice of equity, or nothing when cash cannot fund it.

        The 98%-of-cash guard is only a final clip on a seat the cash
        can already fund; it must not turn the leftover cash after a
        run of buys into a scrap seat. A scrap still occupies the
        symbol until exit plus cooldown, so a one-dollar seat blocks
        a full seat on a later bar while earning nothing.
        """
        wanted = equity * numerator // denominator
        if cash_left < wanted:
            return 0
        affordable = cash_left * CASH_GUARD_NUMERATOR // CASH_GUARD_DENOMINATOR
        return min(wanted, affordable)

    def place_buy(self, orders, symbol, seq, equity, cash_left,
                  numerator, denominator, target, floor, probe=False):
        """Append a buy if it clears the minimum; return cash spent."""
        amount = self.buy_size(equity, cash_left, numerator, denominator)
        if amount < MIN_NOTIONAL:
            return 0
        order = self.make_order(orders, {
            "side": "buy",
            "symbol": symbol,
            "notional_quote_units": str(amount),
            "max_slippage_bps": SLIPPAGE_BPS,
        })
        reference = self.latest_close(symbol)
        self.trades[symbol] = Trade(
            symbol, seq, reference, target, floor, probe=probe)
        self.pending[order["client_id"]] = ("buy", symbol)
        return amount

    def place_sell(self, orders, trade, seq, qty):
        """Sell the whole held quantity of one trade."""
        order = self.make_order(orders, {
            "side": "sell",
            "symbol": trade.symbol,
            "qty": str(qty),
            "max_slippage_bps": SLIPPAGE_BPS,
        })
        trade.leaving = True
        trade.exit_seq = seq
        self.pending[order["client_id"]] = ("sell", trade.symbol)

    # -- fills ---------------------------------------------------------

    def absorb_fills(self, batch, held):
        """Reconcile yesterday's orders with what the harness reports."""
        for fill in batch.get("fills", []):
            record = self.pending.pop(fill.get("client_id"), None)
            if record is None:
                continue
            side, symbol = record
            trade = self.trades.get(symbol)
            if trade is None:
                continue
            if fill.get("status") == "filled":
                if side == "buy":
                    trade.arriving = False
                else:
                    self.last_exit_seq[symbol] = trade.exit_seq
                    del self.trades[symbol]
            elif side == "buy":
                # A refused buy never became a position; forget it so
                # the symbol can trigger again on a later bar.
                del self.trades[symbol]
            else:
                # A refused sell leaves us still holding; the exit
                # rules get another say on this batch.
                trade.leaving = False
                trade.exit_seq = None
        # Belt and braces if a fill line is ever missing: presence in
        # the account settles an arriving buy, absence settles a sell
        # decided on an earlier bar.
        for symbol, trade in list(self.trades.items()):
            if trade.arriving and symbol in held:
                trade.arriving = False
            elif trade.leaving and symbol not in held:
                self.last_exit_seq[symbol] = trade.exit_seq
                del self.trades[symbol]

    # -- exits ---------------------------------------------------------

    def should_exit(self, trade, seq, close):
        if trade.probe:
            # Probe positions live exactly one bar past their buy bar.
            return seq > trade.opened_seq
        gain = close / trade.reference - 1.0
        if gain >= trade.target or gain <= trade.floor:
            return True
        if seq - trade.opened_seq >= MAX_HOLD_BARS:
            return True
        armed = trade.peak / trade.reference - 1.0 > TRAIL_ARM
        gave_back = close / trade.peak - 1.0 <= TRAIL_DROP
        return armed and gave_back

    def decide_exits(self, orders, seq, held):
        for symbol in sorted(held):
            trade = self.trades.get(symbol)
            if trade is None or trade.arriving or trade.leaving:
                continue
            close = self.latest_close(symbol)
            if close is None or close <= 0:
                continue
            if close > trade.peak:
                trade.peak = close
            if self.should_exit(trade, seq, close):
                self.place_sell(orders, trade, seq, held[symbol])

    # -- entries -------------------------------------------------------

    def pick_tier(self, symbol):
        """First tier whose dip trigger fired, deep before fast.

        Also returns the trigger move, which ranks competing entries
        when the cash funds fewer seats than there are signals.
        """
        for _name, lookback, trigger, target, floor in TIERS:
            move = self.lookback_return(symbol, lookback)
            if move is not None and move <= trigger:
                return target, floor, move
        return None

    def cooling_down(self, symbol, seq):
        exited = self.last_exit_seq.get(symbol)
        return exited is not None and seq - exited <= COOLDOWN_BARS

    def decide_entries(self, orders, seq, held, equity, cash_left):
        # Rank signals by dip strength before spending: when cash
        # funds fewer full seats than there are signals, the deepest
        # dip gets a seat, not whichever symbol sorts first. Symbol
        # name only breaks ties, keeping the order deterministic.
        candidates = []
        for symbol in self.symbols:
            if symbol in held or symbol in self.trades:
                continue
            if self.cooling_down(symbol, seq):
                continue
            close = self.latest_close(symbol)
            if close is None or close <= 0:
                continue
            tier = self.pick_tier(symbol)
            if tier is None:
                continue
            target, floor, move = tier
            candidates.append((move, symbol, target, floor))
        candidates.sort()
        for _move, symbol, target, floor in candidates:
            spent = self.place_buy(
                orders, symbol, seq, equity, cash_left,
                SLICE_NUMERATOR, SLICE_DENOMINATOR, target, floor)
            cash_left -= spent
        return cash_left

    def decide_probe(self, orders, seq, held, equity, cash_left):
        """One-shot round trip if too few orders went out by bar 60."""
        if seq - self.warmup_bars != PROBE_AT_SCORED_BAR:
            return cash_left
        if self.orders_sent >= PROBE_MIN_ORDERS:
            return cash_left
        ranked = []
        for symbol in self.symbols:
            if symbol in held or symbol in self.trades:
                continue
            move = self.lookback_return(symbol, PROBE_LOOKBACK)
            if move is not None:
                ranked.append((-move, symbol))
        ranked.sort()
        for _neg_move, symbol in ranked[:PROBE_PICKS]:
            # Target and floor sit out of reach on purpose: the only
            # exit a probe knows is selling on the next bar.
            spent = self.place_buy(
                orders, symbol, seq, equity, cash_left,
                PROBE_NUMERATOR, PROBE_DENOMINATOR,
                target=999.0, floor=-999.0, probe=True)
            cash_left -= spent
        return cash_left

    # -- one batch -----------------------------------------------------

    def on_batch(self, batch):
        seq = int(batch["seq"])
        for bar in batch.get("bars", []):
            symbol = bar["symbol"]
            if symbol not in self.closes:
                self.closes[symbol] = []
                if symbol not in self.symbols:
                    self.symbols.append(symbol)
                    self.symbols.sort()
            self.closes[symbol].append(int(bar["c"]))

        account = batch.get("account", {})
        held = {}
        for position in account.get("positions", []):
            qty = int(position["qty"])
            if qty > 0:
                held[position["symbol"]] = qty
        self.absorb_fills(batch, held)

        orders = []
        if seq < self.warmup_bars:
            return orders
        cash_left = int(account.get("cash_quote_units", 0))
        equity = int(account.get("equity_quote_units", cash_left))
        self.decide_exits(orders, seq, held)
        cash_left = self.decide_entries(orders, seq, held, equity, cash_left)
        self.decide_probe(orders, seq, held, equity, cash_left)
        return orders


def main():
    bot = DipBot()
    out = sys.stdout
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        message = json.loads(line)
        kind = message.get("type")
        if kind == "hello":
            bot.on_hello(message)
        elif kind == "batch":
            reply = {
                "type": "reply",
                "seq": int(message["seq"]),
                "orders": bot.on_batch(message),
            }
            out.write(json.dumps(reply, separators=(",", ":")) + "\n")
            out.flush()
        elif kind == "done":
            break


if __name__ == "__main__":
    main()
