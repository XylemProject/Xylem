# xylem:job xylem:math.ease_out
# xylem:function ease_out_pl

sub ease_out_pl {
    my ($t) = @_;
    return $t * (2 - $t);
}
