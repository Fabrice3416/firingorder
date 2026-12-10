<?php
// Firing Order — "suggest the next engine" form endpoint.
// Validates every field again on the server, blocks spam (honeypot, minimum fill time, rate limit),
// then emails the suggestion. Mail settings live in config.php, which is never committed.
declare(strict_types=1);
header('Content-Type: application/json; charset=utf-8');
header('X-Content-Type-Options: nosniff');

function reply(int $code, string $error = ''): never {
    http_response_code($code);
    echo json_encode($error === '' ? ['ok' => true] : ['ok' => false, 'error' => $error]);
    exit;
}

if ($_SERVER['REQUEST_METHOD'] !== 'POST') reply(405, 'method');

$configFile = __DIR__ . '/config.php';
if (!is_file($configFile)) reply(503, 'config');
$config = require $configFile;

// Only accept posts coming from our own pages.
$origin = $_SERVER['HTTP_ORIGIN'] ?? '';
if ($origin !== '' && !in_array($origin, $config['allowed_origins'], true)) reply(403, 'origin');

// --- Anti-spam ---
if (trim((string)($_POST['website'] ?? '')) !== '') reply(200);           // honeypot filled: pretend success
$started = (int)($_POST['t'] ?? 0);
if ($started <= 0 || (time() * 1000 - $started) < 3000) reply(422, 'too_fast'); // filled in under 3 s

$ip = $_SERVER['REMOTE_ADDR'] ?? 'unknown';
$bucket = sys_get_temp_dir() . '/fo-suggest-' . hash('sha256', $ip . $config['salt']);
$hits = array_filter(
    is_file($bucket) ? (array)json_decode((string)file_get_contents($bucket), true) : [],
    fn($t) => is_int($t) && $t > time() - 3600
);
if (count($hits) >= 5) reply(429, 'rate');                                 // max 5 per hour per address
$hits[] = time();
file_put_contents($bucket, json_encode(array_values($hits)), LOCK_EX);

// --- Validation ---
$clean = fn(string $s): string => trim(preg_replace('/[\x00-\x08\x0B\x0C\x0E-\x1F\x7F]/u', '', $s) ?? '');
$engine  = $clean((string)($_POST['engine'] ?? ''));
$email   = $clean((string)($_POST['email'] ?? ''));
$message = $clean((string)($_POST['message'] ?? ''));
$lang    = ($_POST['lang'] ?? '') === 'en' ? 'en' : 'fr';

if (mb_strlen($engine) < 2 || mb_strlen($engine) > 80) reply(422, 'engine');
if ($email !== '' && (!filter_var($email, FILTER_VALIDATE_EMAIL) || mb_strlen($email) > 120)) reply(422, 'email');
if (mb_strlen($message) > 1000) reply(422, 'message');
if (preg_match_all('/https?:\/\//i', $engine . ' ' . $message) > 2) reply(422, 'message'); // link spam

// --- Send ---
$subject = '=?UTF-8?B?' . base64_encode('Firing Order — moteur suggéré : ' . $engine) . '?=';
$body = "Moteur : $engine\nE-mail : " . ($email ?: '—') . "\nLangue : $lang\n\n$message\n";
$headers = [
    'From: ' . $config['mail_from'],
    'Content-Type: text/plain; charset=UTF-8',
];
if ($email !== '') $headers[] = 'Reply-To: ' . $email; // already validated, cannot carry header injection

if (!mail($config['mail_to'], $subject, $body, implode("\r\n", $headers))) reply(500, 'send');
reply(200);
