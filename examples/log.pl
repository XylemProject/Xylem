# xylem:job xylem:math.log
# xylem:function log_pl

sub log_pl {
    my ($x) = @_;
    if ($x <= 0) {
        return undef;
    }
    return log($x);
}
