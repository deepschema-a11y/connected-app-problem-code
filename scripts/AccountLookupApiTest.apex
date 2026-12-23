// AccountLookupApiTest.apex
@IsTest
private class AccountLookupApiTest {
    @IsTest
    static void userWithoutAccessGetsNothing() {
        insert new Account(Name = 'Secret Co', AccountNumber = 'AB-1234');
        Profile p = [SELECT Id FROM Profile
                     WHERE Name = 'Minimum Access - Salesforce'];
        User u = new User(
            LastName = 'Probe', Alias = 'probe', ProfileId = p.Id,
            Email = 'probe@example.com',
            Username = 'probe' + System.currentTimeMillis() + '@example.com',
            TimeZoneSidKey = 'GMT', LocaleSidKey = 'en_US',
            LanguageLocaleKey = 'en_US', EmailEncodingKey = 'UTF-8');
        System.runAs(u) {
            RestContext.request = new RestRequest();
            RestContext.request.requestURI = '/services/apexrest/accounts/v1/AB-1234';
            RestContext.response = new RestResponse();
            try {
                Assert.isNull(AccountLookupApi.find());
            } catch (QueryException e) {
                Assert.isTrue(true, 'user mode refused the query');
            }
        }
    }
}
