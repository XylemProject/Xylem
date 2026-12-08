# xylem:job xylem:math.hypot_deg
# xylem:function hypot_deg_pl

use POSIX ();

# math.hypot of two values.
sub hypot_deg_pl_hypot {
    my ($p, $q) = @_;
    return sqrt($p * $p + $q * $q);
}

sub hypot_deg_pl {
    my ($a_, $b_) = @_;
    my $h = hypot_deg_pl_hypot($a_, $b_);
    if ($h == 0) {
        return undef;
    }
    return POSIX::asin($a_ / $h) * (180.0 / 3.141592653589793);
}
