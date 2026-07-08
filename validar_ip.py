def es_ip_valida(ip):
    # Divide la cadena por los puntos
    partes = ip.split('.')
    
    # Verifica que tenga exactamente 4 octetos [cite: 12]
    if len(partes) != 4:
        return False
        
    for parte in partes:
        # Verifica que solo sean números y controla los ceros a la izquierda [cite: 15]
        if not parte.isdigit() or (len(parte) > 1 and parte.startswith('0')):
            return False
            
        # Convierte a entero y verifica el rango de un octeto (0-255) [cite: 17]
        if int(parte) < 0 or int(parte) > 255:
            return False
            
    return True