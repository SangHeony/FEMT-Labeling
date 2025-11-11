from urllib.parse import urljoin

def build_public_audio_url(raw_file: str, base: str) -> str:
    """
    raw_file 이 절대 URL(https://...)이면 그대로 반환.
    './split_2018/a.wav' 처럼 상대경로면 base 도메인과 결합해 최종 URL 생성.
    """
    raw = (raw_file or "").strip()
    if raw.startswith("http://") or raw.startswith("https://"):
        return raw
    # './', '/' 제거 후 조인
    cleaned = raw.lstrip("./")
    return urljoin(base.rstrip("/") + "/", cleaned)