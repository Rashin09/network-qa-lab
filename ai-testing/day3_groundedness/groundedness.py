def unsupported_ips(answer, source):
    answer_ip_list=[]
    source_ip_list=[]
    for word in source.split():
        if word.count(".") ==3:
            source_ip_list.append(word)
    for word in answer.split():
        if word.count(".") ==3:
           if word not in source_ip_list:
              answer_ip_list.append(word)

    return answer_ip_list