# xylem:job xylem:math.noise1_safe
# xylem:function noise1_safe_pl

use POSIX ();

# math.floor: Python returns an int (Perl's int() truncates, so floor first).
sub noise1_safe_pl_floori {
    return int(POSIX::floor($_[0]));
}

# math.isfinite: inf - inf and nan - nan are nan, never 0.
sub noise1_safe_pl_isfinite {
    my $v = shift;
    return ($v - $v) == 0;
}

sub noise1_safe_pl {
    my ($x) = @_;
    if (!(noise1_safe_pl_isfinite($x))) {
        return undef;
    }
    my $i = noise1_safe_pl_floori($x);
    my $f = $x - $i;
    my $a_ = (($i * 1103515245 + 12345) & 0x7FFFFFFF) / 0x7FFFFFFF;
    my $b_ = ((($i + 1) * 1103515245 + 12345) & 0x7FFFFFFF) / 0x7FFFFFFF;
    my $u = $f * $f * (3 - 2 * $f);
    return $a_ + ($b_ - $a_) * $u;
}
