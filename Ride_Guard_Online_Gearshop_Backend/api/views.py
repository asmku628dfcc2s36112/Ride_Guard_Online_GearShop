import json
from django.http import HttpResponse, JsonResponse
from django.views.decorators.csrf import csrf_exempt

from .data import PRODUCTS

USERS = []
CARTS = {}


def _json_response(payload, status=200):
    return JsonResponse(payload, status=status, safe=isinstance(payload, dict))


def _parse_request_body(request):
    if not request.body:
        return {}
    try:
        return json.loads(request.body.decode('utf-8'))
    except json.JSONDecodeError:
        return None


def api_root(request):
    return _json_response({'message': 'Ride Guard Online GearShop backend is running.'})


def product_list(request):
    if request.method != 'GET':
        return HttpResponse(status=405)
    return _json_response(PRODUCTS, status=200)


def product_detail(request, product_id):
    if request.method != 'GET':
        return HttpResponse(status=405)
    product = next((item for item in PRODUCTS if item['id'] == product_id), None)
    if not product:
        return _json_response({'message': 'Product not found'}, status=404)
    return _json_response(product)


def _get_user_cart(user_email):
    return CARTS.setdefault(user_email, [])


def _find_product(product_id):
    return next((item for item in PRODUCTS if item['id'] == product_id), None)


def _find_cart_item(cart, product_id):
    return next((item for item in cart if item['id'] == product_id), None)


def _json_error(message, status=400):
    return _json_response({'message': message}, status=status)


@csrf_exempt
def signup(request):
    if request.method != 'POST':
        return HttpResponse(status=405)
    body = _parse_request_body(request)
    if body is None:
        return _json_error('Invalid JSON payload.', 400)

    email = body.get('email')
    password = body.get('password')
    if not email or not password:
        return _json_error('Email and password are required.', 400)

    if any(user['email'] == email for user in USERS):
        return _json_error('User already exists.', 409)

    USERS.append({'email': email, 'password': password})
    return _json_response({'message': 'User created successfully.', 'email': email}, status=201)


@csrf_exempt
def login(request):
    if request.method != 'POST':
        return HttpResponse(status=405)
    body = _parse_request_body(request)
    if body is None:
        return _json_error('Invalid JSON payload.', 400)

    email = body.get('email')
    password = body.get('password')
    if not email or not password:
        return _json_error('Email and password are required.', 400)

    user = next((user for user in USERS if user['email'] == email and user['password'] == password), None)
    if not user:
        return _json_error('Invalid email or password.', 401)

    return _json_response({'message': 'Login successful.', 'email': email})


@csrf_exempt
def cart_detail(request, user_email):
    if request.method != 'GET':
        return HttpResponse(status=405)
    cart = _get_user_cart(user_email)
    return _json_response(cart, status=200)


@csrf_exempt
def cart_add(request):
    if request.method != 'POST':
        return HttpResponse(status=405)
    body = _parse_request_body(request)
    if body is None:
        return _json_error('Invalid JSON payload.', 400)

    user_email = body.get('userEmail')
    product_id = body.get('productId')
    quantity = body.get('quantity', 1)
    if not user_email or not product_id:
        return _json_error('userEmail and productId are required.', 400)

    product = _find_product(product_id)
    if not product:
        return _json_error('Product not found.', 404)

    cart = _get_user_cart(user_email)
    item = _find_cart_item(cart, product_id)
    if item:
        item['quantity'] += quantity if isinstance(quantity, int) else 1
    else:
        cart.append({**product, 'quantity': quantity if isinstance(quantity, int) else 1})

    return _json_response(cart)


@csrf_exempt
def cart_update(request):
    if request.method != 'POST':
        return HttpResponse(status=405)
    body = _parse_request_body(request)
    if body is None:
        return _json_error('Invalid JSON payload.', 400)

    user_email = body.get('userEmail')
    product_id = body.get('productId')
    quantity = body.get('quantity')
    if not user_email or not product_id or not isinstance(quantity, int):
        return _json_error('userEmail, productId and quantity are required.', 400)

    cart = _get_user_cart(user_email)
    for item in cart:
        if item['id'] == product_id:
            item['quantity'] = max(1, quantity)
            break
    CARTS[user_email] = [item for item in cart if item['quantity'] > 0]
    return _json_response(CARTS[user_email])


@csrf_exempt
def cart_remove(request):
    if request.method != 'POST':
        return HttpResponse(status=405)
    body = _parse_request_body(request)
    if body is None:
        return _json_error('Invalid JSON payload.', 400)

    user_email = body.get('userEmail')
    product_id = body.get('productId')
    if not user_email or not product_id:
        return _json_error('userEmail and productId are required.', 400)

    cart = _get_user_cart(user_email)
    CARTS[user_email] = [item for item in cart if item['id'] != product_id]
    return _json_response(CARTS[user_email])
