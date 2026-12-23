// PublicContactForm.apex
public with sharing class PublicContactForm {
    private static final Integer MAX_LEN = 2000;

    @AuraEnabled
    public static void submit(String email, String message) {
        if (String.isBlank(email) || email.length() > 80 ||
            !Pattern.matches('[^@\\s]+@[^@\\s]+\\.[^@\\s]+', email)) {
            throw new AuraHandledException('Enter a valid email address.');
        }
        if (String.isBlank(message) || message.length() > MAX_LEN) {
            throw new AuraHandledException('Enter a message of up to 2000 characters.');
        }
        Case c = new Case(SuppliedEmail = email, Description = message,
                          Origin = 'Web', Subject = 'Website enquiry');
        try {
            insert as user c;
        } catch (Exception e) {
            System.debug(LoggingLevel.ERROR, e.getMessage());
            throw new AuraHandledException('We could not send your message.');
        }
    }
}
