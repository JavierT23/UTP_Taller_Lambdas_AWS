import json

# import requests

def calculator(a:int, b:int , c:str):
    if c == "suma":
        return a + b



def lambda_handler(event, context):
    calculator_data = event ["calculator"]
    a=calculator_data["numero1"]
    b=calculator_data["numero2"]
    funcion = calculator_data["funcion"]
    cal = calculator(int(a),int(b),funcion)
    

    return {
        "statusCode": 200,
        "body": json.dumps({
            "message": f"{cal}",
            # "location": ip.text.replace("\n", "")
        }),
    }
