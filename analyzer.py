import json
log_dict= {
        'info':0,
        'error':0,
        'warning': 0
    }
    
try:
       with open('server.log','r',)as file :
         
        
        for line in file:
            if line.startswith('INFO'):
                log_dict['info'] += 1
            if line.startswith('ERROR'):
                log_dict['error']+= 1
            if line.startswith('WARNING') :
                log_dict['warning']+=1
        print(
    f"Log Analysis Report\n"
    f"{'-' * 10}\n"
    f"INFO: {log_dict['info']}\n"
    f"ERROR: {log_dict['error']}\n"
    f"WARNING: {log_dict['warning']}"
)
        with open('report.json','w',encoding='utf-8')as file:
            json.dump(log_dict,file,indent=4) 


except FileNotFoundError:
        print('file not found')
