# xylem:job xylem:math.noise1
# xylem:function noise1_pl

use POSIX ();

# math.floor: Python returns an int (Perl's int() truncates, so floor first).
sub noise1_pl_floori {
    return int(POSIX::floor($_[0]));
}

sub noise1_pl {
    my ($x) = @_;
    my $i = noise1_pl_floori($x);
    my $f = $x - $i;
    my $a_ = (($i * 1103515245 + 12345) & 0x7FFFFFFF) / 0x7FFFFFFF;
    my $b_ = ((($i + 1) * 1103515245 + 12345) & 0x7FFFFFFF) / 0x7FFFFFFF;
    my $u = $f * $f * (3 - 2 * $f);
    return $a_ + ($b_ - $a_) * $u;
}
