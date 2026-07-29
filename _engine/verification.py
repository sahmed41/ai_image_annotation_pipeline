def fileExtensionCheck(file_name, *expected_extensions):
    for extension in expected_extensions:
        if file_name.endswith(extension):
            return True
    return False