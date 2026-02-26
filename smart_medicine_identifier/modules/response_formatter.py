def format_response(response: str) -> dict:
    if "Medicine not identified clearly." in response:
        return {
            "Medicine Name": "Not identified",
            "Composition": "Not identified",
            "Uses": "Not identified",
            "Dosage": "Not identified",
            "Warnings": "Not identified",
            "Side Effects": "Not identified"
        }
        
    result_dict = {
        "Medicine Name": "",
        "Composition": "",
        "Uses": "",
        "Dosage": "",
        "Warnings": "",
        "Side Effects": ""
    }
    
    lines = response.split('\n')
    current_key = None
    
    for line in lines:
        line_stripped = line.strip()
        if not line_stripped:
            continue
            
        found_key = False
        for key in result_dict.keys():
            if line_stripped.startswith(f"{key}:"):
                current_key = key
                value = line_stripped.replace(f"{key}:", "", 1).strip()
                result_dict[current_key] = value
                found_key = True
                break
                
        if not found_key and current_key:
            # Append multiline content
            result_dict[current_key] += " " + line_stripped
            
    # Clean up excess spaces
    for key in result_dict:
        result_dict[key] = result_dict[key].strip()
        
    return result_dict
