# xylem:job xylem:math.acos_deg
# xylem:function acos_deg_pl

use POSIX ();

sub acos_deg_pl {
    my ($x) = @_;
    if ($x < -1 || $x > 1) {
        return undef;
    }
    return POSIX::acos($x) * (180.0 / 3.141592653589793);
}
