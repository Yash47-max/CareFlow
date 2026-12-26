SHOW GLOBAL VARIABLES LIKE 'local_infile';

SHOW SESSION VARIABLES LIKE 'local_infile';

SET GLOBAL local_infile = 1;  -- Enable local file loading on the server

SHOW GLOBAL VARIABLES LIKE 'local_infile';  -- Verify the setting