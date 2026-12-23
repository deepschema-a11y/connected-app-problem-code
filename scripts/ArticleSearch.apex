// ArticleSearch.apex
public with sharing class ArticleSearch {
    @AuraEnabled(cacheable=true)
    public static List<FAQ__c> search(String term) {
        if (String.isBlank(term) || term.length() < 3 || term.length() > 60) {
            return new List<FAQ__c>();
        }
        String like = '%' + String.escapeSingleQuotes(term)
            .replace('%', '\\%').replace('_', '\\_') + '%';
        return [SELECT Id, Name, Answer__c FROM FAQ__c
                WHERE Public__c = true AND Name LIKE :like
                WITH USER_MODE
                ORDER BY Name LIMIT 20];
    }
}
