# xylem:job xylem:math.asin_deg
# xylem:function asin_deg_pl

use POSIX ();

sub asin_deg_pl {
    my ($x) = @_;
    if ($x < -1 || $x > 1) {
        return undef;
    }
    return POSIX::asin($x) * (180.0 / 3.141592653589793);
}
