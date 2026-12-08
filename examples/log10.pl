# xylem:job xylem:math.log10
# xylem:function log10_pl

use POSIX ();

sub log10_pl {
    my ($x) = @_;
    if ($x <= 0) {
        return undef;
    }
    return POSIX::log10($x);
}
