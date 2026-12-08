# xylem:job xylem:math.circ_in
# xylem:function circ_in_pl

sub circ_in_pl {
    my ($t) = @_;
    return 1 - (1 - $t) ** 0.5;
}
