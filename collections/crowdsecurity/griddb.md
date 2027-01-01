## GridDB collection

A collection for GridDB :
 - GridDB logs parser
 - bruteforce detection

## Acquisition template

Example acquisition for this collection :

```yaml
filenames:
  - /var/lib/gridstore/log/gridstore-*.log
labels:
  type: griddb
```

notes :
 -  Depending on your installation, paths to log files might change
 -  Only relevant if you are manually installing collection
