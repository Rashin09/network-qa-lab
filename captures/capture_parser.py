 
def parse_tcp_packets(text):
    tcp_packets=[]
    
    for line in text.splitlines():
         words = line.split()
         
         src_ip = words[2].rsplit(".", 1)[0]
         dst_ip = words[4].rsplit(".", 1)[0]
         flags =  words[6].rsplit(",", 1)[0].strip("[],")
         packet = {
            "src_ip" : src_ip,
            "dst_ip" : dst_ip,
            "flags" : flags
         }
         tcp_packets.append(packet)
    return tcp_packets     
#print(parse_tcp_packets(text))
def handshake_complete(packets):
    flag_list=[]
    
    for items in packets:
        if items["flags"] =="S" or items["flags"] =="S." or items["flags"] ==".":
           flag_list.append(items["flags"])
    if flag_list[:3] == ['S', 'S.', '.']:
       return True
    else:
        return False    
   
#print(handshake_result)

def dns_questions(dns_text):
    dns_list=[]
    dns_records={}
    for line in dns_text.splitlines():
        words = line.split()
        if "AAAA?" in words:
            index = words.index("AAAA?")  
            dns_records={
                "record": words[index].replace("?",""),
                "name" : words[index+1]
                }
            dns_list.append(dns_records)      
        elif "A?" in words:
            index = words.index("A?")  
            dns_records={
                "record": words[index].replace("?",""),
                "name" : words[index+1]
                        }
            dns_list.append(dns_records)        
       
    return dns_list    
    
