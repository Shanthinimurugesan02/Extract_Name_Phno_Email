CREATE TABLE empower_alerts.events_detail_log_202507 PARTITION OF empower_alerts.events_detail_log

  FOR VALUES FROM ('2025-07-01 00:00:00') TO ('2025-08-01 00:00:00');





CREATE TABLE data_tools.partition_minute_1 PARTITION OF data_tools.partition

  FOR VALUES FROM ('2023-09-19 18:47:50') TO ('2023-09-19 18:48:50');



--
-- Name: drop_or_create_partitions(); Type: FUNCTION; Schema: test_suite; Owner: solr_test_suite
--



CREATE OR REPLACE FUNCTION test_suite.drop_or_create_partitions()
RETURNS VOID AS $$
DECLARE
    query_text TEXT;
    partition_date DATE;
