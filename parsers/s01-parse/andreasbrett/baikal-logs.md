Parser for [Baikal](https://github.com/sabre-io/Baikal) logs. Baikal does not produce dedicated logs but rather sends PHP errors into apache/nginx logs. Both the apache error log and the nginx error log (PHP-FPM via FastCGI) are supported by this parser.

```yaml
---
filenames:
    - /var/log/httpd/error.log
    # or, for nginx + php-fpm:
    # - /var/log/nginx/error.log
labels:
    type: Baikal
```
