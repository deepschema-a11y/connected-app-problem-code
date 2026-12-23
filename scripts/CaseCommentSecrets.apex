// CaseCommentSecrets.apex  (trigger)
trigger CaseCommentSecrets on CaseComment (before insert, before update) {
    SecretGuard.mask(Trigger.new);
}
