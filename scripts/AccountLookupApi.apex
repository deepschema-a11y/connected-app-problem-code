// AccountLookupApi.apex
@RestResource(urlMapping='/accounts/v1/*')
global with sharing class AccountLookupApi {
    global class View {
        public String name;
        public String accountNumber;
    }

    @HttpGet
    global static View find() {
        RestRequest req = RestContext.request;
        String num = req.requestURI.substringAfterLast('/');
        if (!Pattern.matches('[A-Z0-9-]{4,20}', num)) {
            RestContext.response.statusCode = 400;
            return null;
        }
        List<Account> found = [SELECT Name, AccountNumber FROM Account
                               WHERE AccountNumber = :num
                               WITH USER_MODE LIMIT 1];
        if (found.isEmpty()) {
            RestContext.response.statusCode = 404;
            return null;
        }
        View v = new View();
        v.name = found[0].Name;
        v.accountNumber = found[0].AccountNumber;
        return v;
    }
}
