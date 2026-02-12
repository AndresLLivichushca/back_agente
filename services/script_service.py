class ScriptService:

    @staticmethod
    def generate(text: str, products: list) -> str:
        product_lines = []

        for p in products:
            product_lines.append(
                f"{p['brand']} {p['model']} (código: {p['product_code']})"
            )

        products_text = ", ".join(product_lines)

        refined = (
            f"Deseo información sobre los siguientes productos: {products_text}. "
            f"Mi solicitud es: {text}"
        )

        return refined
