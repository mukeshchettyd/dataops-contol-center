"""
Package initializer for the DataOps Control Center Django project.

This module also installs PyMySQL as a MySQLdb replacement when available,
which improves compatibility on Windows if the native mysqlclient build fails.
"""

try:
    import pymysql  # type: ignore

    pymysql.install_as_MySQLdb()
except Exception:
    # If PyMySQL is not installed we simply ignore the error; Django will
    # still work as long as a compatible MySQL client library is available.
    pass

