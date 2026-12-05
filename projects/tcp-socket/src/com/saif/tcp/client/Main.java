package com.saif.tcp.client;

import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;
import java.io.PrintWriter;
import java.net.Socket;
import java.net.SocketTimeoutException;
import java.util.Scanner;

/** Interactive console client for the line-based TCP echo service. */
public class Main {

    /**
     * Connects to {@code localhost:5000} and sends one console line at a time.
     * For each ordinary line, the client reads and prints one reply with a
     * five-second socket read timeout. It sends {@code exit} (ignoring case)
     * and closes the connection without waiting for a reply.
     *
     * @param args unused command-line arguments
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
