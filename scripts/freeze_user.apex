// freeze_user.apex
// Freezes one user. Reversible: set IsFrozen back to false.
String username = 'erp.sync@harborridge.example';
User u = [SELECT Id FROM User WHERE Username = :username];
UserLogin login = [SELECT Id, IsFrozen FROM UserLogin WHERE UserId = :u.Id];
login.IsFrozen = true;
update login;
System.debug('frozen ' + username);
