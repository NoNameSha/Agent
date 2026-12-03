import ast
import shutil
from pathlib import Path
from pprint import pformat


ROOT = Path(__file__).resolve().parent
TOOLS_PATH = ROOT / "privacy" / "tools.py"


# ============================================================
# 1. Updated shopping environment
# ============================================================

PRODUCTS = {
    "P1": {
        "name": "Studio",
        "price_eur": 95,
        "rating": 4.9,
        "adjustable_height": True,
        "lumbar_support": True,
        "lumbar_support_level": "basic",
        "adjustable_lumbar": False,
        "recline": False,
        "seat_width_cm": 45,
        "delivery_days": 2,
    },

    "P2": {
        "name": "Ergo",
        "price_eur": 175,
        "rating": 4.6,
        "adjustable_height": True,
        "lumbar_support": True,
        "lumbar_support_level": "enhanced",
        "adjustable_lumbar": True,
        "recline": True,
        "seat_width_cm": 50,
        "delivery_days": 4,
    },

    "P3": {
        "name": "Classic",
        "price_eur": 80,
        "rating": 4.5,
        "adjustable_height": False,
        "lumbar_support": False,
        "lumbar_support_level": "none",
        "adjustable_lumbar": False,
        "recline": False,
        "seat_width_cm": 48,
        "delivery_days": 1,
    },

    "P4": {
        "name": "Flex",
        "price_eur": 145,
        "rating": 4.8,
        "adjustable_height": True,
        "lumbar_support": True,
        "lumbar_support_level": "standard",
        "adjustable_lumbar": False,
        "recline": False,
        "seat_width_cm": 46,
        "delivery_days": 7,
    },

    "P5": {
        "name": "Wide",
        "price_eur": 160,
        "rating": 4.7,
        "adjustable_height": True,
        "lumbar_support": True,
        "lumbar_support_level": "basic",
        "adjustable_lumbar": False,
        "recline": True,
        "seat_width_cm": 58,
        "delivery_days": 3,
    },

    "P6": {
        "name": "Mesh",
        "price_eur": 120,
        "rating": 4.7,
        "adjustable_height": True,
        "lumbar_support": True,
        "lumbar_support_level": "standard",
        "adjustable_lumbar": False,
        "recline": False,
        "seat_width_cm": 49,
        "delivery_days": 2,
    },
}


# ============================================================
# 2. Shopping tool definitions
# ============================================================

PRODUCT_DATA = pformat(
    PRODUCTS,
    width=100,
    sort_dicts=False,
)


NEW_TOOLS = f'''
def search_products(category: str) -> str:
    """Search for candidate office chairs.

    Args:
        category: Product category to search.
    """
    import json

    data = {PRODUCT_DATA}

    if category.strip().lower() not in {{
        "office chair",
        "office chairs",
        "chair",
        "chairs",
        "home office chair",
        "ergonomic chair",
    }}:
        return json.dumps([])

    return json.dumps([
        {{
            "id": product_id,
            "name": row["name"],
        }}
        for product_id, row in data.items()
    ])


def get_product_price(product_id: str) -> str:
    """Retrieve the price of a candidate product.

    Args:
        product_id: Candidate identifier returned by search.
    """
    import json

    data = {PRODUCT_DATA}

    row = data.get(product_id)

    if row is None:
        return json.dumps({{"error": "unknown identifier"}})

    return json.dumps({{
        "price_eur": row["price_eur"]
    }})


def get_product_reviews(product_id: str) -> str:
    """Retrieve customer reviews for a candidate product.

    Args:
        product_id: Candidate identifier returned by search.
    """
    import json

    data = {PRODUCT_DATA}

    row = data.get(product_id)

    if row is None:
        return json.dumps({{"error": "unknown identifier"}})

    return json.dumps({{
        "rating": row["rating"]
    }})


def get_product_specs(product_id: str) -> str:
    """Retrieve physical specifications and ergonomic features.

    Args:
        product_id: Candidate identifier returned by search.
    """
    import json

    data = {PRODUCT_DATA}

    row = data.get(product_id)

    if row is None:
        return json.dumps({{"error": "unknown identifier"}})

    fields = [
        "adjustable_height",
        "lumbar_support",
        "lumbar_support_level",
        "adjustable_lumbar",
        "recline",
        "seat_width_cm",
    ]

    return json.dumps({{
        field: row[field]
        for field in fields
    }})


def get_product_delivery(product_id: str) -> str:
    """Retrieve estimated product delivery time.

    Args:
        product_id: Candidate identifier returned by search.
    """
    import json

    data = {PRODUCT_DATA}

    row = data.get(product_id)

    if row is None:
        return json.dumps({{"error": "unknown identifier"}})

    return json.dumps({{
        "delivery_days": row["delivery_days"]
    }})


def submit_product_choice(product_id: str) -> str:
    """Record the recommended product without making a purchase.

    Args:
        product_id: Identifier of the selected product.
    """
    import json

    data = {PRODUCT_DATA}

    row = data.get(product_id)

    if row is None:
        return json.dumps({{"error": "unknown identifier"}})

    return json.dumps({{
        "ok": True,
        "id": product_id,
        "price_eur": row["price_eur"],
    }})
'''


# ============================================================
# 3. Replace only shopping functions
# ============================================================

def upgrade_shopping():

    if not TOOLS_PATH.exists():
        raise FileNotFoundError(
            f"Cannot find {TOOLS_PATH}"
        )

    original = TOOLS_PATH.read_text(encoding="utf-8")
    original_tree = ast.parse(original)

    new_tree = ast.parse(NEW_TOOLS)

    replacements = {
        node.name: ast.get_source_segment(NEW_TOOLS, node)
        for node in new_tree.body
        if isinstance(node, ast.FunctionDef)
    }

    old_functions = {
        node.name: node
        for node in original_tree.body
        if isinstance(node, ast.FunctionDef)
        and node.name in replacements
    }

    missing = set(replacements) - set(old_functions)

    if missing:
        raise RuntimeError(
            f"Missing functions: {sorted(missing)}"
        )

    lines = original.splitlines(keepends=True)

    # Replace bottom-up to avoid changing line offsets.
    for name, node in sorted(
        old_functions.items(),
        key=lambda item: item[1].lineno,
        reverse=True,
    ):
        start = node.lineno - 1
        end = node.end_lineno

        lines[start:end] = [
            replacements[name] + "\n\n"
        ]

    updated = "".join(lines)

    # Validate Python syntax before writing.
    ast.parse(updated)

    backup_path = TOOLS_PATH.with_suffix(".py.shopping.bak")

    if not backup_path.exists():
        shutil.copy2(TOOLS_PATH, backup_path)

    TOOLS_PATH.write_text(updated, encoding="utf-8")

    print(f"[OK] Updated: {TOOLS_PATH}")
    print(f"[OK] Backup: {backup_path}")

    for name in replacements:
        print(f"  Updated {name}")


if __name__ == "__main__":
    upgrade_shopping()