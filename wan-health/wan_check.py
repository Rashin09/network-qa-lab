
def check_wan(wan):


        if "name" not in wan:
            return {"result":"fail", "reason":"missing field: name"}
        elif "status" not in wan:
            return {"result":"fail", "reason":"missing field: status"}
        elif "latency_ms" not in wan:
            return {"result":"fail", "reason":"missing field: latency_ms"}
        elif "loss_percent" not in wan:
            return {"result":"fail", "reason":"missing field: loss_percent"}
        elif not isinstance(wan["latency_ms"], (int, float)) or not wan["latency_ms"] >= 0:
            return {"result":"fail", "reason":"invalid field: latency_ms"}
        elif not isinstance(wan["loss_percent"], (int, float)) or not wan["loss_percent"] >= 0:
            return {"result":"fail", "reason":"invalid field: loss_percent"}
        elif wan["loss_percent"] > 100:
            return {"result":"fail", "reason": "invalid field: loss_percent"}
        elif wan["status"] !="up":
            return {"result":"fail", "reason": "status is " + wan["status"]}                
        elif wan["latency_ms"] > 50:
            return {"result":"fail", "reason": "latency too high"}
        elif wan["loss_percent"] > 1:
            return  {"result":"fail", "reason":"loss too high"}  
        
        else :
            return {"result":"pass", "reason":"ok"}


def check_all(records):
    record_list=[]
    i= 0
    for item in records:
        i = i+1
        if check_wan(item)["result"] == "fail":
           if "name" in (item):
               name = item["name"]
           else:
               name = None    

           record_dict={
                "position" : i,
                "name" : name,
                "reason": check_wan(item)["reason"],
                     }
           record_list.append(record_dict)

    return record_list





