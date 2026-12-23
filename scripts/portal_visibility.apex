// portal_visibility.apex
// Lists which of a sample of cases a portal user can read.
Id portalUser = [SELECT Id FROM User
                 WHERE Username = 'client.test@example.com'].Id;
List<Case> sample = [SELECT Id, CaseNumber, AccountId FROM Case
                     ORDER BY CreatedDate DESC LIMIT 200];
Set<Id> ids = new Map<Id, Case>(sample).keySet();
for (UserRecordAccess a : [SELECT RecordId, HasReadAccess FROM UserRecordAccess
                           WHERE UserId = :portalUser AND RecordId IN :ids]) {
    if (a.HasReadAccess) {
        System.debug(a.RecordId);
    }
}
