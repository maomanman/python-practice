import requests

# ---------- 正向用例 ----------
resp = requests.get('https://api.github.com/users/maomanman')

# 第一层：状态码 —— 请求成功了吗
assert resp.status_code == 200, resp.status_code

# 第二层：响应结构 —— 返回的东西符合契约吗
assert resp.headers['Content-Type'].startswith('application/json'), resp.headers['Content-Type']

data = resp.json()
assert isinstance(data['id'], int), data['id']
assert isinstance(data['login'], str), data['login']

# 第三层：业务语义 —— 内容对不对
assert data['login'] == 'maomanman', data['login']
assert data['id'] > 0, data['id']
assert data['public_repos'] > 0, data['public_repos']

# ---------- 反向用例：断言有没有鉴别力 ----------
bad = requests.get('https://api.github.com/users/no-such-user-111111111')
assert bad.status_code == 404, bad.status_code
assert bad.json()['message'] == 'Not Found', bad.json()['message']

print(f'断言全通过！data[\'id\'] = {data["id"]} data[\'login\'] = {data["login"]}')
