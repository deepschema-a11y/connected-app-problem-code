// SecretGuard.apex
public with sharing class SecretGuard {
    private static final Pattern RULE = Pattern.compile(
        '(AKIA[0-9A-Z]{16})|(-----BEGIN [A-Z ]*PRIVATE KEY-----)');

    public static void mask(List<CaseComment> comments) {
        for (CaseComment c : comments) {
            if (String.isBlank(c.CommentBody)) continue;
            Matcher m = RULE.matcher(c.CommentBody);
            if (m.find()) {
                c.CommentBody = m.replaceAll('[credential removed]');
            }
        }
    }
}
