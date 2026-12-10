<?php
// Copy this file to config.php on the server and fill it in. config.php is ignored by git:
// the recipient address and the salt must never be published.
return [
    // Where suggestions are sent.
    'mail_to' => 'you@example.com',
    // Sender: use an address of your own domain so the mail is not flagged as spam.
    'mail_from' => 'Firing Order <no-reply@dev-dynamics.org>',
    // Pages allowed to post the form.
    'allowed_origins' => ['https://firingorder.dev-dynamics.org'],
    // Any long random string, used to anonymise visitor addresses in the rate limiter.
    'salt' => 'change-me-to-a-long-random-string',
];
