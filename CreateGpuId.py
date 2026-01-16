import re

GPU_FAMILY_KEYWORDS = {
    "RX": ["RX"],
    "RTX": ["RTX"],
}

def normalize_gpu_vendor(raw_vendor: str) -> str | None:
    if not raw_vendor:
        return None
    raw_vendor = raw_vendor.strip().upper()
    if "AMD" in raw_vendor:
        return "AMD"
    if "NVIDIA" in raw_vendor:
        return "NVIDIA"
    return None


def normalize_gpu_family_and_model(raw_gpu_name: str) -> tuple[str | None, str | None]:
    """
    예:
    - 'RX 9060' -> ('RX', '9060')
    - 'RTX 4060 Ti' -> ('RTX', '4060TI')
    """
    if not raw_gpu_name:
        return None, None

    raw = raw_gpu_name.upper().replace(" ", "")

    # RX / RTX 판별
    family = None
    if "RTX" in raw:
        family = "RTX"
    elif "RX" in raw:
        family = "RX"

    # 모델 번호 추출
    m = re.search(r"(RX|RTX)(\d{3,4}(?:TI|SUPER)?)", raw)
    if not m:
        return family, None

    model = m.group(2)
    return family, model


def build_gpu_id(product_spec: dict) -> dict:
    """
    products JSON 한 행을 받아 gpu_id 생성
    """
    vendor = normalize_gpu_vendor(product_spec.get("그래픽 제조사"))
    family, model = normalize_gpu_family_and_model(product_spec.get("그래픽 카드"))

    if not (vendor and family and model):
        return {
            "gpu_id": None,
            "vendor": vendor,
            "family": family,
            "model": model,
            "status": "FAILED"
        }

    gpu_id = f"{vendor}_{family}_{model}"

    return {
        "gpu_id": gpu_id,
        "vendor": vendor,
        "family": family,
        "model": model,
        "status": "OK"
    }
