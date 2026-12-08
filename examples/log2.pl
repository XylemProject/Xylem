# xylem:job xylem:math.log2
# xylem:function log2_pl

# math.log2.
sub log2_pl_log2 {
    return log($_[0]) / log(2);
}

sub log2_pl {
    my ($x) = @_;
    if ($x <= 0) {
        return undef;
    }
    return log2_pl_log2($x);
}
