import re, shutil, time

conf_path = '/home/mozo/.openclaw/workspace/docker/nginx-proxy/conf.d/default.conf'
content = open(conf_path).read()

if '/taohuadao/' in content:
    print('ALREADY_EXISTS')
else:
    shutil.copy(conf_path, conf_path + '.bak-taohuadao-' + str(int(time.time())))

    lines = [
        '    location /taohuadao/ {',
        '        alias /var/www/reports/taohuadao/;',
        '        index index.html;',
        '        try_files $uri $uri/ =404;',
        '    }',
        '',
    ]
    block = chr(10).join(lines)

    # Insert before the last "location / {" line
    last_catch_all = content.rfind('    location / {')
    if last_catch_all == -1:
        idx = content.rfind('}')
        content = content[:idx] + block + '}'
    else:
        content = content[:last_catch_all] + block + chr(10) + content[last_catch_all:]

    open(conf_path, 'w').write(content)
    print('ADDED')
