#include <math.h>
#include <pybind11/pybind11.h>
#include <pybind11/stl.h>

#include <array>
#include <vector>


using namespace std;



class Delayer{
    public:
    const size_t sample_rate;
    float delay_echo;
    float delay_volume;
    int delay_samples;

    float delay_feedback;
    float delay_max;
    size_t delay_read = delay_samples;
    size_t delay_write = 0;

    std::vector<double> delayed;
    std::vector<double> last_delayed;

    public:
    Delayer(
        float d_echo,
        const float d_volume,
        const float d_feedback,
        const float d_max,
        const size_t s_rate):
        delay_echo(d_echo),
        delay_volume(d_volume),
        delay_feedback(d_feedback),
        delay_max(d_max),
        sample_rate(s_rate)
        {
        delay_samples = static_cast<size_t>(delay_echo * sample_rate);
        size_t buff_s = static_cast<size_t>(delay_max * sample_rate * 2);
        std::vector<double> dd(buff_s, 0.0);
        std::vector<double> l_delayed(buff_s, 0.0);
        delayed = dd;
        last_delayed = l_delayed;
        }



    std::vector <double> Delay(
        std::vector <double> signals,
        const size_t frames
    ){
        delay_read = (delay_write + delay_samples) % delay_samples;
        for(size_t i = 0; i < frames; i++){
            delay_read = delay_read % delay_samples;
            delay_write = delay_write % delay_samples;
            signals[i] += delayed[delay_read];
            delayed[delay_write] = signals[i] * delay_feedback;
            signals[i] *= delay_volume;
            delay_read++;
            delay_write++;
        }
        return signals;
    }



    void Up_delay(){
        if(delay_echo + 0.2 <= 2){
            delay_echo += 0.2;
            delay_samples = static_cast<size_t>(delay_echo * sample_rate);
        }
    }

    void Down_delay(){
        if(delay_echo - 0.2 > 0){
            delay_echo -= 0.2;
            delay_samples = static_cast<size_t>(delay_echo * sample_rate);
        }
    }
};

std::vector <double> LPF(
    const std::vector <double>& curr_signal,
    const double last_signal,
    const std::vector <double>& curr_lpf
            ){
            std::vector <double> res = curr_signal;
            if(res.empty()){return res;}

            res[0] = last_signal + curr_lpf[0] * (res[0] - last_signal);

            for(size_t i = 1; i < res.size(); i++){
                res[i] = res[i-1] + curr_lpf[i-1] * (res[i] - res[i-1]);
            }
            return res;
            }



namespace py = pybind11;

PYBIND11_MODULE(cycles, m){
    py::class_<Delayer>(m, "Delayer")
        .def(py::init<float, float, float, float, int>())
        .def_readwrite("delay_echo", &Delayer::delay_echo)
        .def_readwrite("delay_volume", &Delayer::delay_volume)
        .def_readwrite("delay_feedback", &Delayer::delay_feedback)
        .def_readwrite("delay_max", &Delayer::delay_max)

        .def("Delay", &Delayer::Delay)
        .def("Up_delay", &Delayer::Up_delay)
        .def("Down_delay", &Delayer::Down_delay);

    m.def("LPF", &LPF);
}

