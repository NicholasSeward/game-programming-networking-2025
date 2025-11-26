#include <boost/asio.hpp>
#include <iostream>
#include <string>
#include <cstdlib>
int main()
{
    try {
        boost::asio::io_context ioContext;
        boost::asio::ip::tcp::resolver resolver(ioContext);
        auto endpoints = resolver.resolve("127.0.0.1", "6060");

        boost::asio::ip::tcp::socket socket(ioContext);
        boost::asio::connect(socket, endpoints);

        const std::string request = "11 5\n";
        boost::asio::write(socket, boost::asio::buffer(request));

        std::string response;
        boost::asio::read_until(socket, boost::asio::dynamic_buffer(response), '\n');

        std::cout << response;
        return EXIT_SUCCESS;
    } catch (const std::exception& ex) {
        std::cerr << "Error: " << ex.what() << std::endl;
        return EXIT_FAILURE;
    }
}

