
# Lista de productos de ejemplo
products = [
    {
        "id": 1,
        "name": "iPhone 13",
        "description": "The latest iPhone from Apple",
        "price": 999.99,
        "currency": "USD",
        "in_stock": True
    },
    {
        "id": 2,
        "name": "Samsung Galaxy S21",
        "description": "The latest Samsung phone",
        "price": 899.99,
        "currency": "USD",
        "in_stock": True
    },
    {
        "id": 3,
        "name": "Google Pixel 6",
        "description": "The latest Google phone",
        "price": 799.99,
        "currency": "USD",
        "in_stock": False
    }
]


# Método para mostrar los productos
def display_products(products):
    product_list = []

    for product in products:
        product_info = (
            f"{product['name']} - "
            f"{product['description']} - "
            f"{product['price']} {product['currency']}"
        )

        product_list.append(product_info)

    return product_list
