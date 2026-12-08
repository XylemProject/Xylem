# bench2 harness: Perl (Tier I, float-sum). Protocol and policy: xylem/bench2/driver.py.
# perl bench2_harness.pl <port.pl | @identity | @light | @heavy> <function> <arity>
use strict;
use warnings;
use Time::HiRes ();

sub xylem_bench_identity { return $_[0]; }
sub xylem_bench_light { return $_[0] + 1.0; }
sub xylem_bench_heavy { my $x = $_[0]; $x = $x * 1.0000001 + 0.5 for 1 .. 64; return $x; }

my ($sel, $name) = @ARGV;
my $fn;
if ($sel =~ /^@(\w+)$/) {
    no strict 'refs';
    $fn = \&{"main::xylem_bench_$1"};
} else {
    my $rc = do $sel;
    die "cannot load $sel: $@" if $@;
    no strict 'refs';
    $fn = \&{"main::$name"};
}
die "function not found: $name" unless defined &$fn;
$| = 1;

sub now_ns { return int(Time::HiRes::clock_gettime(Time::HiRes::CLOCK_MONOTONIC()) * 1e9); }

sub bench2 {
    my ($cases, $loops) = @_;
    my $acc = 0.0;
    my $t0 = now_ns();
    for (1 .. $loops) {
        for my $a (@$cases) { $acc += $_ for $fn->(@$a); }    # list return folds each element in order
    }
    return (now_ns() - $t0, $acc);
}

my @cases;
while (my $line = <STDIN>) {
    my @f = split ' ', $line;
    next unless @f;
    my $ok = eval {
        if ($f[0] eq 'quit') { exit 0; }
        elsif ($f[0] eq 'cases') {
            @cases = ();
            for (1 .. $f[1]) { my $l = <STDIN>; push @cases, [map { $_ + 0.0 } split ' ', $l]; }
            print "ok\n";
        } elsif ($f[0] eq 'call') {
            my @r = $fn->(@{ $cases[$f[1]] });
            @r = @{ $r[0] } if @r == 1 && ref $r[0] eq 'ARRAY';
            print "ok " . scalar(@r) . " " . join(' ', map { sprintf('%.17g', $_) } @r) . "\n";
        } elsif ($f[0] eq 'bench2') {
            my ($ns, $acc) = bench2(\@cases, $f[1]);
            printf "ok %d %.17g\n", $ns, $acc;
        } else { print "err unknown request\n"; }
        1;
    };
    unless ($ok) { my $e = $@; $e =~ s/\n/ /g; print "err $e\n"; }
}
