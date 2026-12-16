"""SLVX Superliquidity Field — 10-line Python Client for Algo-Traders (Arbitrum One)."""

import json
import urllib.request

FEED_URL = "https://kvarengi.github.io/slvx-signal-feed/signal.json"


def get_demon0_signal(url: str = FEED_URL) -> dict:
    with urllib.request.urlopen(url, timeout=8) as resp:
        return json.loads(resp.read().decode("utf-8"))


if __name__ == "__main__":
    data = get_demon0_signal()
    sig = data["signal"]
    print(f"Valve: {sig['valve_state']} ({sig['valve_open']*100:.1f}%) | Phi_SL: {sig['phi_sl']}")
    print(f"Market A (SLVXPool): ${sig['market_a_spot_usdc']} | Market B (1inch LOP): ${sig['market_b_1inch_target_usdc']} | Window: {sig['arb_window_bps']} bps")
    print(f"1inch LOP Order Hash: {data['oneinch_lop_v4_order']['order_hash']}")
