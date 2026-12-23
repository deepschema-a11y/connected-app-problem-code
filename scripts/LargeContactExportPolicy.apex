// LargeContactExportPolicy.apex
global class LargeContactExportPolicy implements TxnSecurity.EventCondition {
    public Boolean evaluate(SObject event) {
        if (!(event instanceof ApiEvent)) {
            return false;
        }
        ApiEvent api = (ApiEvent) event;
        String entities = api.QueriedEntities == null ? '' : api.QueriedEntities;
        Decimal rows = api.RowsProcessed == null ? 0 : api.RowsProcessed;
        return entities.contains('Contact') && rows > 10000;
    }
}
