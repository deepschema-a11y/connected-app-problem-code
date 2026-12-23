// PurgeOldLeads.apex
public with sharing class PurgeOldLeads implements Database.Batchable<SObject>,
        Database.Stateful {
    private Boolean dryRun;
    private Integer seen = 0;

    public PurgeOldLeads(Boolean dryRun) { this.dryRun = dryRun; }

    public Database.QueryLocator start(Database.BatchableContext bc) {
        Date cutoff = Date.today().addMonths(-24);
        Datetime created = Datetime.now().addMonths(-24);
        return Database.getQueryLocator(
            [SELECT Id FROM Lead
             WHERE IsConverted = false AND CreatedDate < :created
               AND (LastActivityDate = null OR LastActivityDate < :cutoff)]);
    }

    public void execute(Database.BatchableContext bc, List<Lead> scope) {
        seen += scope.size();
        if (!dryRun) {
            delete scope;
        }
    }

    public void finish(Database.BatchableContext bc) {
        System.debug((dryRun ? 'Would delete ' : 'Deleted ') + seen + ' leads');
    }
}
