CREATE TRIGGER my_trigger
AFTER UPDATE ON my_table
FOR EACH STATEMENT   -- runs only once even if 100 rows updated
EXECUTE FUNCTION log_update();
