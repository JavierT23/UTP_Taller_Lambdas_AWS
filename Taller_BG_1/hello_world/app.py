import json

# import requests


def lambda_handler(event, context):
    
    print(f'Name: {event['name']}')
    name = event.get("name", "Tu Nombre")  
    return {
        "statusCode": 200,
        "body": json.dumps({
            "message": f"hello world {name}",
            # "location": ip.text.replace("\n", "")
        }),
    }
