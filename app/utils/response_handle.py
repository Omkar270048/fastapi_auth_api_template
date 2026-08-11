def handle_response(success: bool, data=None, message=None, error_message=None):
    return {
        "success": success,
        "data": data,
        "message": message,
        "error_message": error_message
    }