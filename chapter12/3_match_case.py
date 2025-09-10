def http_status(status):
    match status:
        case 200:
            return "ok"
        case 300:
            return "Good Bye!"
        case 400:
            return "Internal Server Error"
        case _:
            return "Unknown status"
        
print(http_status(500))