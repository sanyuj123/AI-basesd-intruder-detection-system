import requests

# This sample client demonstrates how clients can discover the server's default model (raptor-mini)
# and then make requests that explicitly include a model identifier.

SERVER = 'http://127.0.0.1:5000'

def main():
    # 1) Discover server defaults
    r = requests.get(SERVER + '/api/config')
    r.raise_for_status()
    cfg = r.json()
    print('Server config:', cfg)

    default_model = cfg.get('default_model')
    print('Default model the server expects clients to use:', default_model)

    # 2) Example request to an imaginary inference endpoint on your server
    # (Your server may not expose a model inference endpoint. This is a demonstration of including a model hint.)
    headers = {
        'X-Model-Name': default_model  # clients should pass model name in header or body as required
    }

    # Example payload -- adapt to your real inference endpoint
    payload = {'text': 'Hello — please use the server default model for this request.'}

    try:
        r = requests.post(SERVER + '/api/mock_infer', headers=headers, json=payload, timeout=5)
        print('Inference response:', r.status_code, r.text)
    except Exception as e:
        print('Could not call inference endpoint (not present in this demo):', e)

if __name__ == '__main__':
    main()
