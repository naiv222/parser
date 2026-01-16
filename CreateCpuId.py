import re

CPU_FAMILY_MAP = {
    "라이젠3": "Ryzen 3",
    "라이젠5": "Ryzen 5",
    "라이젠7": "Ryzen 7",
    "라이젠9": "Ryzen 9",
    "코어i3": "Core i3",
    "코어i5": "Core i5",
    "코어i7": "Core i7",
    "코어i9": "Core i9",
}

def normalize_cpu_vendor(raw_vendor: str) -> str | None:
    if not raw_vendor:
        return None
    raw_vendor = raw_vendor.strip().upper()
    if "AMD" in raw_vendor:
        return "AMD"
    if "INTEL" in raw_vendor:
        return "INTEL"
    return None


def normalize_cpu_family(raw_cpu_type: str) -> str | None:
    """
    예:
    - '라이젠5-5세대' -> 'Ryzen 5'
    - '코어i5-14세대' -> 'Core i5'
    """
    if not raw_cpu_type:
        return None

    raw = raw_cpu_type.replace(" ", "").lower()

    for k, v in CPU_FAMILY_MAP.items():
        if k in raw:
            return v

    return None


def normalize_cpu_model(raw_cpu_number: str) -> str | None:
    """
    예:
    - '8400F'
    - '14600K'
    """
    if not raw_cpu_number:
        return None

    raw = raw_cpu_number.upper().strip()
    m = re.search(r"\b(\d{4,5}[A-Z]{0,2})\b", raw)
    return m.group(1) if m else None


def build_cpu_id(product_spec: dict) -> dict:
    """
    products JSON 한 행을 받아 cpu_id 생성
    """
    vendor = normalize_cpu_vendor(product_spec.get("CPU 제조사"))
    family = normalize_cpu_family(product_spec.get("CPU 종류"))
    model = normalize_cpu_model(product_spec.get("CPU 넘버"))

    if not (vendor and family and model):
        return {
            "cpu_id": None,
            "vendor": vendor,
            "family": family,
            "model": model,
            "status": "FAILED"
        }

    cpu_id = f"{vendor}_{family.replace(' ', '_').upper()}_{model}"

    return {
        "cpu_id": cpu_id,
        "vendor": vendor,
        "family": family,
        "model": model,
        "status": "OK"
    }
