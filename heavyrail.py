import requests 
import dotenv
import os
dotenv.load_dotenv()
HRAPI = os.environ["HEAVYRAILAPI"]
crs = "GLQ"

reqUrl = f"https://api1.raildata.org.uk/1010-live-departure-board-dep1_2/LDBWS/api/20220120/GetDepBoardWithDetails/{crs}"
                    
headersList = {
"User-Agent":"",
 "x-apikey": HRAPI,
}

payload = ""

response = requests.request("GET", reqUrl, data = payload, headers = headersList)
body = response.json()
for service in body["trainServices"]:
    org = service["origin"][0]["locationName"]
    dst = service["destination"][0]["locationName"]
    time = service["std"]
    oper = service["operator"]

    stops = []

    print(f"the {time} {oper} service from {org} to {dst}")
    for stop in service["subsequentCallingPoints"][0]["callingPoint"]:
        stops.append(stop["locationName"])

    print("This train will call at;", ", ".join(stops),"where this train terminates.")