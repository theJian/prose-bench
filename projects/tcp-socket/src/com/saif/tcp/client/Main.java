package com.saif.tcp.client;

import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;
import java.io.PrintWriter;
import java.net.Socket;
import java.net.SocketTimeoutException;
import java.util.Scanner;

/**
 * Console client for the TCP echo server. Run {@link #main(String[])} to send
 * lines from standard input and print the server's replies.
 */
public class Main {

    /**
     * Connects to {@code localhost:5000} with a five-second socket read timeout.
     * The client reads a reply after sending each line. If the line lowercases
     * to {@code exit}, the server closes the connection without a reply, so the
     * client closes its socket as soon as it sends that line.
     */
    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);
        try (Socket socket = new Socket("localhost", 5000)) {
            socket.setSoTimeout(5000);
            BufferedReader input = new BufferedReader(new InputStreamReader(socket.getInputStream()));
            PrintWriter output = new PrintWriter(socket.getOutputStream(), true);
            String toServer;
            do {
                System.out.println("Enter string: ");
                toServer = scanner.nextLine();
                output.println(toServer);
                if (!toServer.toLowerCase().equals("exit")) {
                    String fromServer = input.readLine();
                    System.out.println(fromServer);
                }
            } while (!toServer.toLowerCase().equals("exit"));

        } catch (SocketTimeoutException s) {
            System.out.println("The socket timed out");
        } catch (IOException e) {
            System.out.println("Client Error: " + e.getMessage());
        }
    }
}
