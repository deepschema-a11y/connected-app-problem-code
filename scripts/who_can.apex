// who_can.apex
// Prints the effective object access of one user.
Id userId = [SELECT Id FROM User WHERE Username = 'erp.sync@harborridge.example'].Id;
for (UserEntityAccess a : [SELECT EntityDefinition.QualifiedApiName,
                                  IsReadable, IsCreatable, IsUpdatable, IsDeletable
                           FROM UserEntityAccess
                           WHERE UserId = :userId
                             AND EntityDefinition.QualifiedApiName IN
                                 ('Account', 'Contact', 'Opportunity', 'Case')]) {
    System.debug(a.EntityDefinition.QualifiedApiName + ' read=' + a.IsReadable
        + ' create=' + a.IsCreatable + ' edit=' + a.IsUpdatable
        + ' delete=' + a.IsDeletable);
}
