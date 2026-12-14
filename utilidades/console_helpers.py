def helper_pedir(prompt: str, default: str = "") -> str:
    sufijo = f"[{default}]" if default else ""
    valor = input(f"{prompt}{sufijo}: ").strip()
    return valor if valor else default