// offboard_check.apex
// Lists what still points at a departing user. Change the username.
User u = [SELECT Id FROM User WHERE Username = 'leaver@harborridge.example'];
System.debug('tokens: ' + [SELECT COUNT() FROM OauthToken WHERE UserId = :u.Id]);
System.debug('scheduled jobs: ' +
    [SELECT COUNT() FROM CronTrigger WHERE CreatedById = :u.Id AND State != 'DELETED']);
System.debug('apex classes last changed: ' +
    [SELECT COUNT() FROM ApexClass WHERE LastModifiedById = :u.Id]);
System.debug('permission set assignments: ' +
    [SELECT COUNT() FROM PermissionSetAssignment WHERE AssigneeId = :u.Id]);
