import requests


def get_token():
    with open(r'../git-token.txt', 'r') as f:
        token = f.read().strip()
    return token


def test_user_info():
    headers = {'Authorization': f"Bearer {get_token()}"}
    res = requests.get('https://api.github.com/user', headers=headers)
    data = res.json()
    assert res.status_code == 200, res.status_code
    assert data['login'], data['login']
    assert data['id'] > 0, data['id']

    return data['login']


def test_post_echo():
    payload = {'username': 'maomanman', 'age': 33}
    res = requests.post('https://httpbin.org/post', json=payload)
    data = res.json()
    assert res.status_code == 200, res.status_code
    assert data['json'] == payload, data['json']
    assert data['headers']['Content-Type'].startswith('application/json'), data['headers']['Content-Type']


def test_no_token():
    res = requests.get('https://api.github.com/user')
    assert res.status_code == 401, res.status_code
    assert res.json()['message'] == "Requires authentication", res.json()['message']


if __name__ == '__main__':
    user = test_user_info()
    print(f"get 断言通过！{user}")

    test_post_echo()
    print(f'post 断言通过！')

    test_no_token()
    print("no token 断言通过！")
