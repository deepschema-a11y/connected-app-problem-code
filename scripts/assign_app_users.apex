// assign_app_users.apex
// Assigns a permission set to every user who already holds a token for one app.
String appName = 'Email Sync';
PermissionSet ps = [SELECT Id FROM PermissionSet WHERE Name = 'App_Email_Sync'];
Set<Id> users = new Set<Id>();
for (OauthToken t : [SELECT UserId FROM OauthToken WHERE AppName = :appName]) {
    users.add(t.UserId);
}
for (PermissionSetAssignment a : [SELECT AssigneeId FROM PermissionSetAssignment
                                  WHERE PermissionSetId = :ps.Id]) {
    users.remove(a.AssigneeId);
}
List<PermissionSetAssignment> add = new List<PermissionSetAssignment>();
for (User u : [SELECT Id FROM User WHERE Id IN :users AND IsActive = true]) {
    add.add(new PermissionSetAssignment(AssigneeId = u.Id, PermissionSetId = ps.Id));
}
System.debug('Would assign ' + add.size() + ' users');
// Uncomment after checking the count:
// insert add;
