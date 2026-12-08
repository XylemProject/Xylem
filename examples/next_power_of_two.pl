# xylem:job xylem:math.next_power_of_two
# xylem:function next_power_of_two_pl

sub next_power_of_two_pl {
    my ($n) = @_;
    my $p = 1;
    $p *= 2 while $p < $n;
    return $p;
}
