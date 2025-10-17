#!/usr/bin/perl
use strict;
use warnings;

# Текст для поиска email-адресов
my $text = "Please contact us at support\@example.com or sales\@company.org for more information. You can also reach john.doe\@test.net";

# Регулярное выражение для поиска email-адресов
my @emails = $text =~ /([a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,})/g;

# Вывод найденных email-адресов
print "Found emails: " . join(", ", @emails) . "\n";

# Генерация случайного имени файла
my @chars = ('a'..'z', 'A'..'Z', '0'..'9');
my $random_filename = "email_result_";
for (1..8) {
    $random_filename .= $chars[rand @chars];
}
$random_filename .= ".txt";

# Сохранение результатов в файл
open(my $fh, '>', $random_filename) or die "Could not open file '$random_filename': $!";
print $fh "Found emails: " . join(", ", @emails) . "\n";
close($fh);

print "Results saved to: $random_filename\n";