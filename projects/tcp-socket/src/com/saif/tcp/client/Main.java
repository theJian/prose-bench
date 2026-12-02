package com.saif.tcp.client;

import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;
import java.io.PrintWriter;
import java.net.Socket;
import java.net.SocketTimeoutException;
import java.util.Scanner;

/**
 * Console client for the echo server in {@link com.saif.tcp.server.Main}.
 * Start the server first, then invoke {@link #main(String[])} to connect to
 * {@code localhost:5000}. Each entered line goes to the server and its echo
 * is printed. Enter lowercase {@code exit} to end the session without
 * waiting for a reply.
 */
public class Main {

    /**
     * Read requests from standard input and print responses to standard
     * output. A socket read timeout of five seconds ends the session with
     * a diagnostic. Socket EOF prints {@code null} and prompts for
     * another input line.
     *
     * @param args unused command-line arguments
     * @throws java.util.NoSuchElementException if the client requests
     *         another console line after standard input is exhausted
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
