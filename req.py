def getStaticForRequests(m,database, requests):
    url_dict = {}
    for entry in database:
        user_id, short_url, actual_url = entry.split()
        if short_url not in url_dict:
            url_dict[short_url] = [actual_url, 0]
    for req in requests:
        if req in url_dict:
            url_dict[req][1] += 1
    result = []
    for req in requests:
        if req in url_dict:
            result.append([url_dict[req][0], str(url_dict[req][1])])
    return result        

        
