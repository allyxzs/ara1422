"""Tsiolkovsky rocket-equation laboratory (ideal, no losses)."""
import math

G0 = 9.80665

DEMO_INPUT = {"isp_s": 320, "wet_mass_kg": 120000, "dry_mass_kg": 18000,
              "payload_kg": 6000, "target_dv_m_s": 9400}

def _pos(name, v):
    if not isinstance(v, (int, float)) or isinstance(v, bool) or not math.isfinite(v) or v <= 0:
        raise ValueError(name + " must be a positive number")
    return float(v)

def analyze(inp):
    isp = _pos("isp_s", inp.get("isp_s"))
    wet = _pos("wet_mass_kg", inp.get("wet_mass_kg"))
    dry = _pos("dry_mass_kg", inp.get("dry_mass_kg"))
    payload = _pos("payload_kg", inp.get("payload_kg", 1))
    target = _pos("target_dv_m_s", inp.get("target_dv_m_s", 1))
    if dry >= wet:
        raise ValueError("dry_mass_kg must be smaller than wet_mass_kg")
    if payload > dry:
        raise ValueError("payload_kg cannot exceed dry_mass_kg")
    ve = isp * G0
    ratio = wet / dry
    dv = ve * math.log(ratio)
    mf_target = wet * math.exp(-target / ve)
    return {
        "delta_v_m_s": round(dv, 2),
        "mass_ratio": round(ratio, 4),
        "propellant_kg": round(wet - dry, 2),
        "propellant_fraction": round((wet - dry) / wet, 4),
        "payload_fraction": round(payload / wet, 4),
        "exhaust_velocity_m_s": round(ve, 2),
        "propellant_for_target_kg": round(wet - mf_target, 2),
        "margin_m_s": round(dv - target, 2),
        "verdict": "feasible" if dv >= target else "short",
    }

def stages_total_dv(stages):
    """Sum ideal delta-v over stages; each stage drops its dry mass before the next."""
    total = 0.0
    for s in stages:
        total += analyze({**s, "payload_kg": min(s.get("payload_kg", 1), s["dry_mass_kg"]),
                          "target_dv_m_s": 1})["delta_v_m_s"]
    return round(total, 2)

def demo():
    return {"input": dict(DEMO_INPUT), "result": analyze(DEMO_INPUT),
            "reference_date": "2026-12-18", "note": "fixed fictional stage, offline"}

def chart_svg():
    bars = []
    for isp in (250, 300, 350, 450):
        r = analyze({**DEMO_INPUT, "isp_s": isp})
        bars.append((f"Isp {isp} s", r["delta_v_m_s"], "m/s"))
    mx = max(v for _l, v, _u in bars)
    rows = []
    for i, (lab, v, unit) in enumerate(bars):
        y = 70 + i * 54; w = int(430 * v / mx)
        rows.append(f'<text x="24" y="{y+20}" fill="#c9d6e2" font-size="15">{lab}</text>'
                    f'<rect x="250" y="{y}" width="{w}" height="26" rx="13" fill="#fb923c"/>'
                    f'<text x="{262+w}" y="{y+20}" fill="#f2f6fb" font-size="15" font-weight="bold">{v:.0f} {unit}</text>')
    h = 70 + len(bars) * 54 + 24
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 820 {h}" font-family="system-ui,sans-serif">'
            f'<rect width="820" height="{h}" rx="24" fill="#0a0f16"/>'
            '<text x="24" y="42" fill="#f2f6fb" font-size="21" font-weight="bold">Delta-v vs Isp (demo stage)</text>'
            + "".join(rows) + "</svg>\n")
