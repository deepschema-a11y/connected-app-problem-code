// grant_temporary.apex
// Gives one user an app permission set for 14 days.
String username = 'consultant@harborridge.example';
String permSetName = 'App_Data_Loader';
User u = [SELECT Id FROM User WHERE Username = :username];
PermissionSet ps = [SELECT Id FROM PermissionSet WHERE Name = :permSetName];
insert new PermissionSetAssignment(
    AssigneeId = u.Id,
    PermissionSetId = ps.Id,
    ExpirationDate = Datetime.now().addDays(14));
