package com.saif.tcp.client;

import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;
import java.io.PrintWriter;
import java.net.Socket;
import java.net.SocketTimeoutException;
import java.util.Scanner;

/**
 * Runs the console client for the line-based echo server on localhost port 5000.
 * {@link #main(String[])} uses one connection for the console session and
 * prints the server's echoes to the console.
 */
public class Main {

    /**
     * Prompts for lines until one lowercases to {@code exit}. Sends that line
     * before closing the connection without waiting for a reply. Socket reads
     * have a five-second timeout. Connection and read errors are printed to the
     * console and end the session.
     *
     * @param args unused command-line arguments
     */
    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);
        try (Socket socket = new Socket("localhost", 5000)) {
            socket.setSoTimeout(5000);
            BufferedReader input = new BufferedReader(new InputStreamReader(socket.getInputStream()));
            PrintWriter output = new PrintWriter(socket.getOutputStream(), true);
            while (true) {
                System.out.println("Enter string: ");
                String request = scanner.nextLine();
                output.println(request);
                if (request.toLowerCase().equals("exit")) {
                    break;
                }

                String reply = input.readLine();
                System.out.println(reply);
            }

        } catch (SocketTimeoutException s) {
            System.out.println("The socket timed out");
        } catch (IOException e) {
            System.out.println("Client Error: " + e.getMessage());
        }
    }
}
